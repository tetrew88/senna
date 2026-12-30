"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageTimeToLiveResetted
    target = ElementStorageTarget()