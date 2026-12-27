"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFilePathUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFilePathUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFilePathUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFilePathUpdated
    target = BytesConfigFileTarget()
