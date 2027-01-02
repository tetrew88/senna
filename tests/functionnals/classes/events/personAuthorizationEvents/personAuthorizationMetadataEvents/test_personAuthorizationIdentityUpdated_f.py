"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationIdentityUpdated
    target = PersonAuthorizationTarget()
