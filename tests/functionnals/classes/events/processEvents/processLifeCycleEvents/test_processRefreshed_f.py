"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processRefreshed import *
from tests.commons.commonTargetEventTests_f import *

class Test_processRefreshed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessRefreshed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessRefreshed
    target = ProcessTarget()
