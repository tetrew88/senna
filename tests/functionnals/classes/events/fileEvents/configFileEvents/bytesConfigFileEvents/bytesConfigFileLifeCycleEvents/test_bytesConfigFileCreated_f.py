"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileCreated
    target = BytesConfigFileTarget()
