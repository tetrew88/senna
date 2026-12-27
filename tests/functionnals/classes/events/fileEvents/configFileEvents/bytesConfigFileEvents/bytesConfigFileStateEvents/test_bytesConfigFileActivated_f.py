"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileActivated
    target = BytesConfigFileTarget()
