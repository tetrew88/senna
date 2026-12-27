"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileTimeToLiveResetted
    target = BytesConfigFileTarget()
