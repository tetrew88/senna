"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageTimeToLiveUpdated
    target = ElementStorageTarget()