"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileLocked
    target = BytesConfigFileTarget()
