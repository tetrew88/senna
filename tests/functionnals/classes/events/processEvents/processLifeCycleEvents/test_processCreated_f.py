"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessCreated
    target = ProcessTarget()
