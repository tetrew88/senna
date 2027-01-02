"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationTimeToLiveResetted
    target = PersonAuthorizationTarget()
