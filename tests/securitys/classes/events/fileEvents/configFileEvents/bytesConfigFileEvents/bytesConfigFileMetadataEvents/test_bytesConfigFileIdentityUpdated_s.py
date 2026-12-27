"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileIdentityUpdated
    target = BytesConfigFileTarget()
