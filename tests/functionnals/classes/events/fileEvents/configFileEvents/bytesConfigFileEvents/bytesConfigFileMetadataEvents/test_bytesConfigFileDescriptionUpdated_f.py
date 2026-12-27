"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileDescriptionUpdated
    target = BytesConfigFileTarget()
