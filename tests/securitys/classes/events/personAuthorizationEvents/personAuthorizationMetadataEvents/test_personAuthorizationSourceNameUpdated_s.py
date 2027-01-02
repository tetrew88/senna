"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationSourceNameUpdated
    target = PersonAuthorizationTarget()
