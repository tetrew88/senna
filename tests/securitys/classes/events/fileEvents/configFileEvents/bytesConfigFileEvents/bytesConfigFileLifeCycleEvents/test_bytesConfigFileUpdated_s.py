"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileUpdated
    target = BytesConfigFileTarget()
