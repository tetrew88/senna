"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileTimeToLiveUpdated
    target = BytesConfigFileTarget()
