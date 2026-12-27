"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileInitialized
    target = BytesConfigFileTarget()
