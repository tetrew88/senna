"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileRequiredKeysUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileRequiredKeysUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileRequiredKeysUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileRequiredKeysUpdated
    target = BytesConfigFileTarget()
