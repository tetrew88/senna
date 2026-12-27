"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileCloned
    target = BytesConfigFileTarget()
