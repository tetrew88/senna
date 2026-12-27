"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentTimeToLiveUpdated
    target = SystemComponentTarget()
