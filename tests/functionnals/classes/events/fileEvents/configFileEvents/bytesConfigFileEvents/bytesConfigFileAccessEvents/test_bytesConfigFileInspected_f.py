"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileInspected
    target = BytesConfigFileTarget()
