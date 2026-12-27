"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileExtraDataUpdated
    target = BytesConfigFileTarget()
