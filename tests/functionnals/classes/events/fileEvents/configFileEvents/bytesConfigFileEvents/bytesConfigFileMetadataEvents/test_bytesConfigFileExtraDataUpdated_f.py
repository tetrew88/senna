"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileExtraDataUpdated
    target = BytesConfigFileTarget()
