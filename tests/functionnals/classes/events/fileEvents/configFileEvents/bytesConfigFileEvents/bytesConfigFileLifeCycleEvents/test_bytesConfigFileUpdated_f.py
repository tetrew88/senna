"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileUpdated
    target = BytesConfigFileTarget()
