"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileIdentityUpdated
    target = JsonLogFileTarget()
