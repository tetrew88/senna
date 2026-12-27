"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessUpdated
    target = ProcessTarget()
