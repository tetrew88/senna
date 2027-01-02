"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationTimeToLiveUpdated
    target = PersonAuthorizationTarget()
