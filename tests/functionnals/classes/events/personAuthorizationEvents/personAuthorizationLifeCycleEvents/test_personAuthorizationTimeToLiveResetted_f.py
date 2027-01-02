"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationTimeToLiveResetted
    target = PersonAuthorizationTarget()
