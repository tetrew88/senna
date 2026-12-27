"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileStateChanged
    target = BytesConfigFileTarget()
