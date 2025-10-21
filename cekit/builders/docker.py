import logging
import subprocess
import os

from cekit.builder import Builder
from cekit.errors import CekitError


logger = logging.getLogger('cekit')


class DockerBuilder(Builder):
    """This class wraps docker build command to build and image"""

    def __init__(self, build_engine, target, params={}):
        """TODO: Implement this function"""
        super(DockerBuilder, self).__init__(build_engine, target, params)
        self.build_engine = build_engine
        self.target = target
        self.params = params

    def check_prerequisities(self):
        """TODO: Implement this function"""
        try:
            subprocess.check_output(['docker', '--version'], stderr=subprocess.STDOUT)
            logger.debug("Docker is available")
        except (subprocess.CalledProcessError, OSError) as e:
            raise CekitError("Docker is not available or not working properly: {}".format(str(e)))

    def build(self):
        """After the source siles are generated, the container image can be built.
        We're using Docker to build the image currently.
        """
        """TODO: Implement this function"""
        self.check_prerequisities()
        
        cmd = ['docker', 'build']
        
        # Add build context (usually current directory)
        build_context = self.params.get('build_context', '.')
        
        # Add tag if specified
        if 'tag' in self.params:
            cmd.extend(['-t', self.params['tag']])
        
        # Add dockerfile if specified
        if 'dockerfile' in self.params:
            cmd.extend(['-f', self.params['dockerfile']])
        
        # Add any additional build args
        if 'build_args' in self.params:
            for key, value in self.params['build_args'].items():
                cmd.extend(['--build-arg', '{}={}'.format(key, value)])
        
        # Add build context at the end
        cmd.append(build_context)
        
        logger.info("Building container image with command: {}".format(' '.join(cmd)))
        
        try:
            subprocess.check_call(cmd)
            logger.info("Container image built successfully")
        except subprocess.CalledProcessError as e:
            raise CekitError("Docker build failed with return code {}: {}".format(e.returncode, str(e)))
