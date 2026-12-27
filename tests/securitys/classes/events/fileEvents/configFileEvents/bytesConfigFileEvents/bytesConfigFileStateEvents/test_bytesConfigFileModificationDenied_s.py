"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileModificationDenied
    target = BytesConfigFileTarget()
