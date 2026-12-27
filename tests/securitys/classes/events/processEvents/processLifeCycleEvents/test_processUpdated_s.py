"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessUpdated
    target = ProcessTarget()
