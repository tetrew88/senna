"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationDescriptionUpdated
    target = PersonAuthorizationTarget()
