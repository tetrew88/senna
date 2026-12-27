"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFilePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFilePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFilePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFilePriorityChanged
    target = BytesConfigFileTarget()
