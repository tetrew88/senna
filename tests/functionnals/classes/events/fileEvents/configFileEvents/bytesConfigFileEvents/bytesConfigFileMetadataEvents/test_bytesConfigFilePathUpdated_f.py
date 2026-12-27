"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFilePathUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFilePathUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFilePathUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFilePathUpdated
    target = BytesConfigFileTarget()
