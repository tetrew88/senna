"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientIdentityUpdated
    target = NetworkClientTarget()
