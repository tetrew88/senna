"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationTimeToLiveUpdated
    target = PersonAuthorizationTarget()
