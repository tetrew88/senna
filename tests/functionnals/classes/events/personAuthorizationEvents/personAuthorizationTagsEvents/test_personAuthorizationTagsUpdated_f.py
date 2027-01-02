"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationTagsEvents.personAuthorizationTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationTagsUpdated
    target = PersonAuthorizationTarget()
