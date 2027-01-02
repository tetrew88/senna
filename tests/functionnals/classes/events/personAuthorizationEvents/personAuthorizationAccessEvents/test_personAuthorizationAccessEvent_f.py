"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationAccessEvents.personAuthorizationAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationAccessEvent
    target = PersonAuthorizationTarget()
