"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileSourceNameUpdated
    target = BytesConfigFileTarget()
