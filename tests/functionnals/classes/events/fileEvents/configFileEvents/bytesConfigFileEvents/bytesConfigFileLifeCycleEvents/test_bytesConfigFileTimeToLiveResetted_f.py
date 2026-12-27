"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileTimeToLiveResetted
    target = BytesConfigFileTarget()
