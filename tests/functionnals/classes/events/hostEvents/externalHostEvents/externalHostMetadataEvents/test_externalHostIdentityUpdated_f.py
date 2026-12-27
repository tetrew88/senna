"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostMetadataEvents.externalHostIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostIdentityUpdated
    target = ExternalHostTarget()
