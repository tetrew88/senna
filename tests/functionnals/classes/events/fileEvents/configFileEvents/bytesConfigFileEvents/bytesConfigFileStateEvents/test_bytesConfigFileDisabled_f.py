"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileDisabled
    target = BytesConfigFileTarget()
