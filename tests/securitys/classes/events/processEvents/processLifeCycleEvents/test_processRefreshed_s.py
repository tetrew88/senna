"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processRefreshed import *
from tests.commons.commonTargetEventTests_s import *

class Test_processRefreshed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessRefreshed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessRefreshed
    target = ProcessTarget()
