"""extra import"""
import tempfile

"""core imports"""
from tests.commons.commonEventTests_s import *
from tests.commons.testHelpers.testTargets import *

class CommonTargetEventTests_s(CommonEventTests_s):
    """
        security tests shared by all the events and errors which have a target

            heritage:
                CommonEventTests_s

            each test class of an event with a target inherit of this class and give also:
                target: target of the class to test (see testTargets.py)

            test scenarios:
                1. The target of a locked event cannot be modified
                2. The secrets of the target (content of a file, config values, addresses...) are never in the event
    """

    target = MainClassTarget()

    def test_security_locked_target(self):
        checksum = self.lockedInstance.checksum

        for methodName in self.target.setTargetMethods:
            assert getattr(self.lockedInstance, methodName)(self.target.build_source()) == False, methodName

        assert self.lockedInstance.checksum == checksum


    def test_security_secrets_of_the_target_never_in_event(self):
        with tempfile.TemporaryDirectory() as directory:
            for source in self.target.get_secret_sources(directory):
                instance = self.eventClass(readOnly=False)
                assert instance.set_target_from_instance(source) == True

                for exported in (instance.to_json(), str(instance), repr(instance), instance.to_bytes().decode(BYTES_ENCODING)):
                    for secret in SECRETS:
                        assert secret not in exported, secret
                        assert secret.encode(BYTES_ENCODING).hex() not in exported, secret
