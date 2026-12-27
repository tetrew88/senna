"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileDescriptionUpdated
    target = BytesConfigFileTarget()
