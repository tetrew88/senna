"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileExpired
    target = BytesConfigFileTarget()
